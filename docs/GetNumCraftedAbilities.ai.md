+++
title = "GetNumCraftedAbilities"
api_version = "101051"
category = "General"
+++

# GetNumCraftedAbilities

Returns the number of crafted abilities available.

## Signature

```lua
GetNumCraftedAbilities()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCraftedAbilities | integer | The number of crafted abilities. |

## Example

```lua
local numCraftedAbilities = GetNumCraftedAbilities()
internalassert(numCraftedAbilities > 0, "GetNumCraftedAbilities returned 0")
for i = 1, numCraftedAbilities do
    local craftedAbilityId = GetCraftedAbilityIdAtIndex(i)
end
