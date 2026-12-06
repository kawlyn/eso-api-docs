+++
title = "GetNumConsolidatedSmithingSets"
api_version = "101051"
category = "General"
+++

# GetNumConsolidatedSmithingSets

Returns the total number of consolidated smithing sets.

## Signature

```lua
GetNumConsolidatedSmithingSets()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSets | integer | The total number of consolidated smithing sets. |

## Example

```lua
for setIndex = 1, GetNumConsolidatedSmithingSets() do
    local setData = ZO_ConsolidatedSmithingSetData:New(setIndex)
end
