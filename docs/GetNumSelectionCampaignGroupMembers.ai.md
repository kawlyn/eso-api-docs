+++
title = "GetNumSelectionCampaignGroupMembers"
api_version = "101051"
category = "Group & Instance"
+++

# GetNumSelectionCampaignGroupMembers

Returns the number of group members currently in the selected campaign.

## Signature

```lua
GetNumSelectionCampaignGroupMembers(luaindex campaignIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignIndex | luaindex | The index of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGroupmates | integer | The number of group members in the campaign. |

## Example

```lua
local count = GetNumSelectionCampaignGroupMembers(selectionIndex)
