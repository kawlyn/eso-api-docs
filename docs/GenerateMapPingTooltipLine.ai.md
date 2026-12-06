+++
title = "GenerateMapPingTooltipLine"
api_version = "101051"
category = "General"
+++

# GenerateMapPingTooltipLine

Generates tooltip line text and color information for a map ping based on the provided pin type and unit tag.

## Signature

```lua
GenerateMapPingTooltipLine(*[MapDisplayPinType|#MapDisplayPinType]* _mapPingType_, *string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mapPingType | [MapDisplayPinType|#MapDisplayPinType] | The type of map pin to generate the tooltip line for. |
| unitTag | string | The unit tag associated with the map ping. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text string for the tooltip line. |
| interfaceColorType | [InterfaceColorType|#InterfaceColorType] | The interface color type for the tooltip line. |
| color | integer | The color value for the tooltip line. |

## Example

```lua
local text = GenerateMapPingTooltipLine(MAP_PIN_TYPE_OBJECTIVE, "player")
