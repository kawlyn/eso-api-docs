+++
title = "GetNumSelectionCampaignFriends"
api_version = "101051"
category = "General"
+++

# GetNumSelectionCampaignFriends

Returns the number of friends currently in the selected campaign.

## Signature

```lua
GetNumSelectionCampaignFriends(*luaindex* _campaignIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the campaign to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFriends | integer | The number of friends in the selected campaign. |

## Example

```lua
local numFriends = GetNumSelectionCampaignFriends(selectionIndex)
