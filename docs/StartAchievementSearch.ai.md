+++
title = "StartAchievementSearch"
api_version = "101051"
category = "General"
+++

# StartAchievementSearch

Initiates a search for achievements using the provided string and optionally forces a refresh of the results.

## Signature

```lua
StartAchievementSearch(*string* _searchString_, *bool* _forceRefresh_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| searchString | string | The text to search for. |
| forceRefresh | bool | If true, forces a refresh of the search results. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
StartAchievementSearch("Dragon", true)
