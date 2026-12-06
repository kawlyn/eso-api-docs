+++
title = "DoesCampaignHaveEmperor"
api_version = "101051"
category = "General"
+++

# DoesCampaignHaveEmperor

Determines if a specific campaign currently has an emperor.

## Signature

```lua
DoesCampaignHaveEmperor(campaignId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasEmperor | bool | True if the campaign has an emperor, otherwise false. |

## Example

```lua
if DoesCampaignHaveEmperor(campaignId) then
    -- Logic to handle the case where an emperor exists
end
