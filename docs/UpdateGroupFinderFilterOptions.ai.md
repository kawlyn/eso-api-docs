+++
title = "UpdateGroupFinderFilterOptions"
api_version = "101051"
category = "Group & Instance"
+++

# UpdateGroupFinderFilterOptions

Updates the filter options for the group finder, optionally resetting the difficulty setting.

## Signature

```lua
UpdateGroupFinderFilterOptions(*bool* _resetDifficulty_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| resetDifficulty | bool | Determines whether to reset the difficulty filter options. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
UpdateGroupFinderFilterOptions(true)
