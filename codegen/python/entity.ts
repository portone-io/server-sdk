import * as path from "@std/path"
import { toSnakeCase } from "../common/casing.ts"
import type { Definition } from "../parser/definition.ts"
import { filterName, PythonWriter } from "./common.ts"
import { annotateDescription, writeDescription } from "./description.ts"

export function generateEntity(
  packagePath: string,
  categoryMap: Map<string, string>,
  entityMap: Map<string, Definition>,
  definition: Definition,
  depth: number,
) {
  const crossRef = new Set<string>()
  const std = new Set<string>([
    "__future__.annotations",
    "typing.Any",
    "typing.Optional",
  ])
  const writer = PythonWriter()
  const name = definition.name
  switch (definition.type) {
    case "object": {
      writer.writeLine("@dataclass")
      writer.writeLine(`class ${name}:`)
      writer.indent()
      writeDescription(
        writer,
        annotateDescription(definition.description ?? "", definition),
      )
      const properties = definition.properties.filter(({ required }) =>
        required
      ).concat(definition.properties.filter(({ required }) => !required))
      if (
        properties.filter(({ type }) => type !== "discriminant").length === 0 &&
        definition.additionalProperties === null
      ) {
        writer.writeLine("pass")
      }
      for (const property of properties) {
        const wrapOptional = (type: string): string => {
          if (!property.required) {
            std.add("dataclasses.field")
            return `Optional[${type}] = field(default=None)`
          }
          return type
        }
        const name = filterName(property.name)
        switch (property.type) {
          case "discriminant":
            break
          case "string":
            writer.writeLine(`${name}: ${wrapOptional("str")}`)
            break
          case "boolean":
            writer.writeLine(`${name}: ${wrapOptional("bool")}`)
            break
          case "number":
            writer.writeLine(`${name}: ${wrapOptional("float")}`)
            break
          case "integer":
            writer.writeLine(`${name}: ${wrapOptional("int")}`)
            break
          case "ref":
            writer.writeLine(
              `${name}: ${wrapOptional(property.value)}`,
            )
            crossRef.add(property.value)
            break
          case "array":
            switch (property.item.type) {
              case "string":
                writer.writeLine(
                  `${name}: ${wrapOptional("list[str]")}`,
                )
                break
              case "boolean":
                writer.writeLine(
                  `${name}: ${wrapOptional("list[bool]")}`,
                )
                break
              case "number":
                writer.writeLine(
                  `${name}: ${wrapOptional("list[float]")}`,
                )
                break
              case "integer":
                writer.writeLine(
                  `${name}: ${wrapOptional("list[int]")}`,
                )
                break
              case "ref":
                writer.writeLine(
                  `${name}: ${wrapOptional(`list[${property.item.value}]`)}`,
                )
                crossRef.add(property.item.value)
                break
              case "discriminant":
              case "object":
              case "oneOf":
              case "enum":
              case "array":
                throw new Error("unsupported array item type", {
                  cause: { definition },
                })
              default:
                throw new Error("unrecognized definition type", {
                  cause: { definition },
                })
            }
            break
          case "object":
            if (property.properties.length !== 0) {
              throw new Error(
                "properties with their properties specified are not supported",
                { cause: { definition } },
              )
            }
            writer.writeLine(`${name}: ${wrapOptional("dict")}`)
            break
          case "enum":
          case "oneOf":
            throw new Error("unsupported property type", {
              cause: { definition },
            })
        }
        const description = ([] as string[]).concat(property.title ?? [])
          .concat(property.description ?? []).join("\n\n")
        writeDescription(writer, annotateDescription(description, property))
      }
      if (definition.additionalProperties) {
        switch (definition.additionalProperties.type) {
          case "ref":
            crossRef.add(definition.additionalProperties.value)
            writer.writeLine(
              `additional_properties: dict[str, ${definition.additionalProperties.value}]`,
            )
            break
          case "integer":
            writer.writeLine("additional_properties: dict[str, int]")
            break
          case "string":
            writer.writeLine("additional_properties: dict[str, str]")
            break
          case "number":
          case "boolean":
          case "object":
          case "oneOf":
          case "discriminant":
          case "enum":
          case "array":
            throw new Error("unsupported additionalProperties type", {
              cause: { definition },
            })
        }
        writeDescription(writer, "추가 데이터")
      }
      writer.outdent()
      break
    }
    case "oneOf": {
      if (definition.variants.length > 1) {
        const variants = definition.variants.map(({ name }) => name).join(", ")
        writer.writeLine(
          `${name} = Union[${variants}, dict]`,
        )
        std.add("typing.Union")
      } else {
        writer.writeLine(`${name} = ${definition.variants[0].name}`)
      }
      writeDescription(
        writer,
        annotateDescription(definition.description ?? "", definition),
      )
      for (const variant of definition.variants) {
        crossRef.add(variant.name)
      }
      break
    }
    case "enum": {
      const variants = definition.variants.map(({ value }) => `"${value}"`)
        .join(", ")
      writer.writeLine(
        `${name} = Union[Literal[${variants}], str]`,
      )
      std.add("typing.Literal")
      std.add("typing.Union")
      writeDescription(
        writer,
        annotateDescription(definition.description ?? "", definition),
      )
      break
    }
    case "string":
    case "boolean":
    case "number":
    case "integer":
    case "array":
    case "ref":
      throw new Error("unsupported entity type", { cause: { definition } })
    default:
      throw new Error("unrecognized definition type", { cause: { definition } })
  }
  const sortedStd = [...std].toSorted()
  const stdGroups: { moduleName: string; names: string[] }[] = []
  for (const std of sortedStd) {
    const dot = std.lastIndexOf(".")
    const moduleName = std.slice(0, dot)
    const name = std.slice(dot + 1)
    const lastModule = stdGroups.at(-1)
    if (lastModule?.moduleName !== moduleName) {
      stdGroups.push({
        moduleName,
        names: [name],
      })
    } else {
      lastModule.names.push(name)
    }
  }
  const stdImports = stdGroups.map(({ moduleName, names }) =>
    `from ${moduleName} import ${names.join(", ")}`
  )
  const sortedRef = [...crossRef].toSorted()
  const refImports = sortedRef.map((ref) => {
    const path = categoryMap.get(ref)?.split(".").map((name) =>
      toSnakeCase(name)
    ).join(".")
    if (!path) {
      throw new Error("unrecognized reference", { cause: { definition } })
    }
    return `from ${".".repeat(depth)}${path}.${
      toSnakeCase(ref)
    } import ${ref}, _deserialize_${toSnakeCase(ref)}, _serialize_${
      toSnakeCase(ref)
    }`
  })
  const imports = stdImports.concat(
    definition.type === "object"
      ? "from dataclasses import dataclass, field"
      : [],
  ).concat(refImports).join("\n")
  const content = (imports.length > 0 ? [imports] : []).concat(writer.content)
    .concat(generateSerializeEntity(definition))
    .concat(generateDeserializeEntity(definition, entityMap))
    .join("\n\n")
  const entityPath = path.join(
    packagePath,
    `${toSnakeCase(definition.name)}.py`,
  )
  Deno.writeTextFileSync(entityPath, content)
}

function generateDeserializeEntity(
  definition: Definition,
  entityMap: Map<string, Definition>,
) {
  const writer = PythonWriter()
  writer.writeLine(
    `def _deserialize_${
      toSnakeCase(definition.name)
    }(obj: Any) -> ${definition.name}:`,
  )
  writer.indent()
  const checkType = (type: string, value: string = "obj") => {
    writer.writeLine(`if not isinstance(${value}, ${type}):`)
    writer.indent()
    writer.writeLine(`raise ValueError("Expected ${type} for ${value}")`)
    writer.outdent()
  }
  const checkKey = (key: string) => {
    writer.writeLine(`if "${key}" not in obj:`)
    writer.indent()
    writer.writeLine(`raise KeyError("Missing required field '${key}'")`)
    writer.outdent()
  }
  switch (definition.type) {
    case "object": {
      checkType("dict")
      const allProperties = []
      const properties = definition.properties.filter(({ required }) =>
        required
      ).concat(definition.properties.filter(({ required }) => !required))
      for (const property of properties) {
        const name = filterName(property.name)
        if (property.required) {
          checkKey(property.name)
        } else {
          writer.writeLine(`if "${property.name}" in obj:`)
          writer.indent()
        }
        writer.writeLine(`${name} = obj["${property.name}"]`)
        switch (property.type) {
          case "discriminant":
            writer.writeLine(`if ${name} != "${property.value}":`)
            writer.indent()
            writer.writeLine(
              `raise ValueError("Expected '${property.value}' for ${name}")`,
            )
            writer.outdent()
            break
          case "string":
            checkType("str", name)
            allProperties.push(name)
            break
          case "boolean":
            checkType("bool", name)
            allProperties.push(name)
            break
          case "number":
            checkType("(float, int)", name)
            allProperties.push(name)
            break
          case "integer":
            checkType("int", name)
            allProperties.push(name)
            break
          case "ref":
            writer.writeLine(
              `${name} = _deserialize_${toSnakeCase(property.value)}(${name})`,
            )
            allProperties.push(name)
            break
          case "array":
            checkType("list", name)
            writer.writeLine(`for i, item in enumerate(${name}):`)
            writer.indent()
            switch (property.item.type) {
              case "string":
                checkType("str", "item")
                break
              case "boolean":
                checkType("bool", "item")
                break
              case "number":
                checkType("(float, int)", "item")
                break
              case "integer":
                checkType("int", "item")
                break
              case "ref":
                writer.writeLine(
                  `item = _deserialize_${
                    toSnakeCase(property.item.value)
                  }(item)`,
                )
                writer.writeLine(`${name}[i] = item`)
                break
              case "discriminant":
              case "object":
              case "oneOf":
              case "enum":
              case "array":
                throw new Error("unsupported array item type", {
                  cause: { definition },
                })
              default:
                throw new Error("unrecognized definition type", {
                  cause: { definition },
                })
            }
            writer.outdent()
            allProperties.push(name)
            break
          case "object":
            checkType("dict", name)
            allProperties.push(name)
            break
          case "enum":
          case "oneOf":
            throw new Error("unsupported property type", {
              cause: { definition },
            })
        }
        if (!property.required) {
          writer.outdent()
          writer.writeLine("else:")
          writer.indent()
          writer.writeLine(`${name} = None`)
          writer.outdent()
        }
      }
      if (definition.additionalProperties) {
        writer.writeLine("additional_properties = {}")
        writer.writeLine("for key, value in obj.items():")
        writer.indent()
        writer.writeLine(
          `if key in [${
            properties.map(({ name }) => `"${name}"`).join(", ")
          }]:`,
        )
        writer.indent()
        writer.writeLine("continue")
        writer.outdent()
        switch (definition.additionalProperties.type) {
          case "ref":
            writer.writeLine(
              `additional_properties[key] = _deserialize_${
                toSnakeCase(definition.additionalProperties.value)
              }(value)`,
            )
            break
          case "integer":
            checkType("int", "value")
            writer.writeLine("additional_properties[key] = value")
            break
          case "string":
            checkType("str", "value")
            writer.writeLine("additional_properties[key] = value")
            break
          case "number":
          case "boolean":
          case "object":
          case "oneOf":
          case "discriminant":
          case "enum":
          case "array":
            throw new Error("unsupported additionalProperties type", {
              cause: { definition },
            })
        }
        writer.outdent()
        allProperties.push("additional_properties")
      }
      writer.writeLine(`return ${definition.name}(${allProperties.join(", ")})`)
      break
    }
    case "oneOf": {
      for (const variant of definition.variants) {
        writer.writeLine("try:")
        writer.indent()
        writer.writeLine(
          `return _deserialize_${toSnakeCase(variant.name)}(obj)`,
        )
        writer.outdent()
        writer.writeLine("except Exception:")
        writer.indent()
        writer.writeLine("pass")
        writer.outdent()
      }
      writer.writeLine(
        `raise ValueError("Expected ${definition.name}")`,
      )
      break
    }
    case "enum":
      writer.writeLine("return obj")
      break
    case "string":
    case "boolean":
    case "number":
    case "integer":
    case "array":
    case "ref":
      throw new Error("unsupported entity type", { cause: { definition } })
    default:
      throw new Error("unrecognized definition type", { cause: { definition } })
  }
  writer.outdent()
  return writer.content
}

function generateSerializeEntity(definition: Definition) {
  const writer = PythonWriter()
  writer.writeLine(
    `def _serialize_${
      toSnakeCase(definition.name)
    }(obj: ${definition.name}) -> Any:`,
  )
  writer.indent()
  writer.writeLine("if isinstance(obj, dict):")
  writer.indent()
  writer.writeLine("return obj")
  writer.outdent()
  switch (definition.type) {
    case "enum":
      writer.writeLine("return obj")
      break
    case "object": {
      writer.writeLine("entity = {}")
      if (definition.additionalProperties) {
        switch (definition.additionalProperties.type) {
          case "ref":
            writer.writeLine(
              "for key, value in obj.additional_properties.items():",
            )
            writer.indent()
            writer.writeLine(
              `entity[key] = _serialize_${
                toSnakeCase(definition.additionalProperties.value)
              }(value)`,
            )
            writer.outdent()
            break
          case "integer":
          case "string":
            writer.writeLine("entity.update(obj.additional_properties)")
            break
          case "number":
          case "boolean":
          case "object":
          case "oneOf":
          case "discriminant":
          case "enum":
          case "array":
        }
      }
      const properties = definition.properties.filter(({ required }) =>
        required
      ).concat(definition.properties.filter(({ required }) => !required))
      for (const property of properties) {
        const name = filterName(property.name)
        if (!property.required) {
          writer.writeLine(`if obj.${name} is not None:`)
          writer.indent()
        }
        switch (property.type) {
          case "discriminant":
            writer.writeLine(`entity["${property.name}"] = "${property.value}"`)
            break
          case "string":
          case "boolean":
          case "number":
          case "integer":
          case "object":
            writer.writeLine(`entity["${property.name}"] = obj.${name}`)
            break
          case "ref":
            writer.writeLine(
              `entity["${property.name}"] = _serialize_${
                toSnakeCase(property.value)
              }(obj.${name})`,
            )
            break
          case "array":
            switch (property.item.type) {
              case "string":
              case "boolean":
              case "number":
              case "integer":
                writer.writeLine(`entity["${property.name}"] = obj.${name}`)
                break
              case "ref":
                writer.writeLine(
                  `entity["${property.name}"] = list(map(_serialize_${
                    toSnakeCase(property.item.value)
                  }, obj.${name}))`,
                )
                break
              case "discriminant":
              case "object":
              case "oneOf":
              case "enum":
              case "array":
                throw new Error("unsupported array item type", {
                  cause: { definition },
                })
              default:
                throw new Error("unrecognized definition type", {
                  cause: { definition },
                })
            }
            break
          case "enum":
          case "oneOf":
            throw new Error("unsupported property type", {
              cause: { definition },
            })
        }
        if (!property.required) writer.outdent()
      }
      writer.writeLine("return entity")
      break
    }
    case "oneOf": {
      for (const variant of definition.variants) {
        writer.writeLine(
          `if isinstance(obj, ${variant.name}):`,
        )
        writer.indent()
        writer.writeLine(`return _serialize_${toSnakeCase(variant.name)}(obj)`)
        writer.outdent()
      }
      break
    }
    case "string":
    case "boolean":
    case "number":
    case "integer":
    case "array":
    case "ref":
      throw new Error("unsupported entity type", { cause: { definition } })
    default:
      throw new Error("unrecognized definition type", { cause: { definition } })
  }
  return writer.content
}
