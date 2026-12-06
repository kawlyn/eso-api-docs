+++
title = "CreateBackgroundListFilter"
api_version = "101051"
category = "General"
+++

# CreateBackgroundListFilter

Creates a background task for filtering a list based on the provided search text and returns the task ID.

## Signature

```lua
CreateBackgroundListFilter(*[BackgroundListFilterTarget|#BackgroundListFilterTarget]* _target_, *string* _searchText_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| target | [BackgroundListFilterTarget|#BackgroundListFilterTarget] | The target list to filter. |
| searchText | string | The text to search for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the created background search task. |

## Example

```lua
local searchTaskId = CreateBackgroundListFilter(filterTarget, contextSearch.searchText)
