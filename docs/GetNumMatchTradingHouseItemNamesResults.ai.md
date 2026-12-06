+++
title = "GetNumMatchTradingHouseItemNamesResults"
api_version = "101051"
category = "General"
+++

# GetNumMatchTradingHouseItemNamesResults

Returns the number of matching item names found for the specified task ID.

## Signature

```lua
GetNumMatchTradingHouseItemNamesResults(*integer* _taskId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The task ID for the item name search. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numResults | integer:nilable | The number of matching item names found, or nil if no results exist. |

## Example

```lua
local nameMatchId = 12345
local numResults = GetNumMatchTradingHouseItemNamesResults(nameMatchId)
if numResults then
    for resultIndex = 1, numResults do
        local name, _ = GetMatchTradingHouseItemNamesResult(nameMatchId, resultIndex)
    end
end
