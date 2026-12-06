+++
title = "IsVeterancySeasonActive"
api_version = "101051"
category = "General"
+++

# IsVeterancySeasonActive

Checks whether the current veteran reward season is active.

## Signature

```lua
IsVeterancySeasonActive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActive | bool | None |

## Example

```lua
if IsVeterancySeasonActive() then
    ZO_VETERANCY_MANAGER:RefreshRankData()
end
