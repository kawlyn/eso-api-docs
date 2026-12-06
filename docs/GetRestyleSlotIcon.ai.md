+++
title = "GetRestyleSlotIcon"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetRestyleSlotIcon

Returns the texture file path for the icon of a specific restyle slot based on the provided mode, set index, and slot.

## Signature

```lua
GetRestyleSlotIcon([RestyleMode|#RestyleMode] restyleMode, luaindex restyleSetIndex, integer restyleSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode (e.g., dye, style). |
| restyleSetIndex | luaindex | The index of the restyle set. |
| restyleSlot | integer | The specific slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture file path for the icon, or `ZO_NO_TEXTURE_FILE` if no icon exists. |

## Example

```lua
local iconFile = GetRestyleSlotIcon(RESTYLE_MODE_DYE, 1, 0)
if iconFile == ZO_NO_TEXTURE_FILE then
    iconFile = ZO_NO_TEXTURE_FILE
end
