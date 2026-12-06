+++
title = "MatchTradingHouseItemNames"
api_version = "101051"
category = "General"
+++

# MatchTradingHouseItemNames

Initiates a search for trading house items based on a text string and returns a task ID.

## Signature

```lua
MatchTradingHouseItemNames(*string* _searchText_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| searchText | string | The text string to search for in trading house item names. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer:nilable | The ID of the pending match task, or nil if the task could not be started. |

## Example

```lua
local taskId = MatchTradingHouseItemNames("Sword")
