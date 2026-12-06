+++
title = "QueryCampaignSelectionData"
api_version = "101051"
category = "General"
+++

# QueryCampaignSelectionData

Triggers a query for campaign selection data, often used to refresh the campaign browser or related UI elements.

## Signature

```lua
QueryCampaignSelectionData()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_CampaignBrowser_Gamepad:OnShowing()
    self:RegisterEvents()
    self.dataRegistration:Refresh()
    QueryCampaignSelectionData()
end
