+++
title = "GetCraftedAbilityIdAtIndex"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityIdAtIndex

Returns the ID of the crafted ability at the specified index.

## Signature

```lua
GetCraftedAbilityIdAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | Index of the crafted ability to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability at the specified index. |

## Example

```lua
local numCraftedAbilities = GetNumCraftedAbilities()
for i = 1, numCraftedAbilities do
    local craftedAbilityId = GetCraftedAbilityIdAtIndex(i)
    print(craftedAbilityId)
end
