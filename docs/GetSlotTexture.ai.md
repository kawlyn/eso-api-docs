+++
title = "GetSlotTexture"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotTexture

Retrieves the texture and activation animation for a specific action slot on a hotbar.

## Signature

```lua
GetSlotTexture(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| texture | string | The texture path for the slot. |
| weapontexture | string | The weapon texture path for the slot. |
| activationAnimation | string | The activation animation path for the slot. |

## Example

```lua
local slotIndex = 1
local category = HOTBAR_CATEGORY_MAIN
local icon, weaponIcon, anim = GetSlotTexture(slotIndex, category)
