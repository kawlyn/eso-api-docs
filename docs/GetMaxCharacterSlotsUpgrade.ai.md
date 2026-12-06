+++
title = "GetMaxCharacterSlotsUpgrade"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetMaxCharacterSlotsUpgrade

Returns the maximum number of character slots available to the player.

## Signature

```lua
GetMaxCharacterSlotsUpgrade()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxCharacterSlotsUpgrade | integer | The maximum number of character slots available to the player. |

## Example

```lua
local maxSlots = GetMaxCharacterSlotsUpgrade()
if currentUnlock < maxSlots then
    print("You can unlock more character slots.")
end
