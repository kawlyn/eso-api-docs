+++
title = "SetCardinalDirection"
api_version = "101051"
category = "General"
+++

# SetCardinalDirection

Sets the text label and direction value for a compass cardinal direction element.

## Signature

```lua
SetCardinalDirection(string directionName, string font, integer cardinalDirection)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| directionName | string | The text label for the direction. |
| font | string | The font to use for the text. |
| cardinalDirection | integer | The direction value (e.g., NORTH, EAST, SOUTH, WEST). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
container:SetCardinalDirection("N", "ZoFontGame", CARDINAL_DIRECTION_NORTH)
