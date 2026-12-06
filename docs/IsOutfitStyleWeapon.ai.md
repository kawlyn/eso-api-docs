+++
title = "IsOutfitStyleWeapon"
api_version = "101051"
category = "General"
+++

# IsOutfitStyleWeapon

Checks if the specified outfit style ID represents a weapon type.

## Signature

```lua
IsOutfitStyleWeapon(*integer* _outfitStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isWeapon | bool | True if the style is a weapon, false otherwise. |

## Example

```lua
local isWeapon = IsOutfitStyleWeapon(styleId)
