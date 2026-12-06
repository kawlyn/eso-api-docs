+++
title = "AddBackgroundListFilterType"
api_version = "101051"
category = "General"
+++

# AddBackgroundListFilterType

Adds a specific filter type to a background list filter task.

## Signature

```lua
AddBackgroundListFilterType(*integer* _taskId_, *[BackgroundListFilterType|#BackgroundListFilterType]* _filterType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the background list filter task. |
| filterType | [BackgroundListFilterType|#BackgroundListFilterType] | The filter type to add to the task. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local searchTaskId = 1
local searchFilter = BACKGROUND_LIST_FILTER_TYPE_NAME
AddBackgroundListFilterType(searchTaskId, searchFilter)
