+++
title = "GetSelectionCampaignCurrentAllianceLock"
api_version = "101051"
category = "General"
+++

# GetSelectionCampaignCurrentAllianceLock

Returns the alliance that the selected campaign is currently locked to.

## Signature

```lua
GetSelectionCampaignCurrentAllianceLock(luaindex campaignIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| `campaignIndex` | `luaindex` | The index of the campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| `lockedToAlliance` | `[Alliance|#Alliance]` | The alliance the campaign is locked to. |

## Example

```lua
local alliance = GetSelectionCampaignCurrentAllianceLock(selectionIndex)
