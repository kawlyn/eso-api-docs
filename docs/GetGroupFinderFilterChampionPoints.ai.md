+++
title = "GetGroupFinderFilterChampionPoints"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterChampionPoints

Retrieves the current champion points value for the group finder filter.

## Signature

```lua
GetGroupFinderFilterChampionPoints()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championPoints | integer | The current champion points value for the group finder filter. |

## Example

```lua
local championPoints = GetGroupFinderFilterChampionPoints()
if championPoints == 0 then
    -- Handle zero case
else
    -- Handle non-zero case
end
