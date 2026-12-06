+++
title = "IsSmithingTraitKnownForPattern"
api_version = "101051"
category = "General"
+++

# IsSmithingTraitKnownForPattern

Checks whether a specific smithing trait is known for a given crafting pattern.

## Signature

```lua
IsSmithingTraitKnownForPattern(luaindex patternIndex, ItemTraitType traitType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | The index of the crafting pattern to check. |
| traitType | ItemTraitType | The trait type to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| known | bool | True if the trait is known for the pattern, false otherwise. |

## Example

```lua
local patternIndex = 1
local traitType = ITEM_TRAIT_TYPE_IMPROVEMENT
local isTraitKnown = IsSmithingTraitKnownForPattern(patternIndex, traitType)
if isTraitKnown then
    print("Trait is known")
end
