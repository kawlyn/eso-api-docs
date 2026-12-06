+++
title = "GetCampaignMatchResultFromHistoryByMatchIndex"
api_version = "101051"
category = "General"
+++

# GetCampaignMatchResultFromHistoryByMatchIndex

Retrieves campaign match history results for a specific match index, indicating if a record exists and if the match was a win.

## Signature

```lua
GetCampaignMatchResultFromHistoryByMatchIndex(luaindex matchIndex, id64:nilable campaignKey)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| matchIndex | luaindex | The index of the match to retrieve. |
| campaignKey | id64:nilable | The campaign key to filter results by (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRecord | bool | True if a record exists for the match index. |
| wasAWin | bool | True if the match was a win. |

## Example

```lua
local numRequiredPlacementMatches = 5
for i = 1, numRequiredPlacementMatches do
    local hasRecord, wasAWin = GetCampaignMatchResultFromHistoryByMatchIndex(i)
    if hasRecord then
        if wasAWin then
            print("Match " .. i .. " was a win.")
        end
    end
end
