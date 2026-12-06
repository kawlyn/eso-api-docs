+++
title = "GenerateUnitNameTooltipLine"
api_version = "101051"
category = "General"
+++

# GenerateUnitNameTooltipLine

Generates a tooltip line for a unit name, returning the formatted text and its associated color information.

## Signature

```lua
GenerateUnitNameTooltipLine(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to generate the tooltip line for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The formatted unit name string. |
| interfaceColorType | [InterfaceColorType|#InterfaceColorType] | The interface color type associated with the unit. |
| color | integer | The color integer associated with the unit. |

## Example

```lua
local text = GenerateUnitNameTooltipLine("player")
