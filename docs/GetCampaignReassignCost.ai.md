+++
title = "GetCampaignReassignCost"
api_version = "101051"
category = "General"
+++

# GetCampaignReassignCost

Returns the cost required to reassign a campaign based on the specified reassignment request type.

## Signature

```lua
GetCampaignReassignCost(*[CampaignReassignmentRequestType|#CampaignReassignmentRequestType]* _reassignType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| reassignType | CampaignReassignmentRequestType | The type of campaign reassignment request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost associated with the reassignment request. |

## Example

```lua
local cost = GetCampaignReassignCost(CAMPAIGN_REASSIGN_TYPE_IMMEDIATE)
