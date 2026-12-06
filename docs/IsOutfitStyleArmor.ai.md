+++
title = "IsOutfitStyleArmor"
api_version = "101051"
category = "General"
+++

# IsOutfitStyleArmor

Checks if the specified outfit style ID represents an armor type.

## Signature

```lua
IsOutfitStyleArmor(*integer* _outfitStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isArmor | bool | `true` if the outfit style is an armor type, otherwise `false`. |

## Example

```lua
local isArmor = IsOutfitStyleArmor(outfitStyleId)
if isArmor then
    print("This is an armor style.")
end
