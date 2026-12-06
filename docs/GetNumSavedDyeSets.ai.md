+++
title = "GetNumSavedDyeSets"
api_version = "101051"
category = "General"
+++

# GetNumSavedDyeSets

Returns the total number of saved dye sets.

## Signature

```lua
GetNumSavedDyeSets()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSavedDyeSets | integer | The total number of saved dye sets. |

## Example

```lua
local numSavedSets = GetNumSavedDyeSets()
for i = 1, numSavedSets do
    -- Logic to handle saved dye sets
end
