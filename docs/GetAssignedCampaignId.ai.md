+++
title = "GetAssignedCampaignId"
api_version = "101051"
category = "General"
+++

# GetAssignedCampaignId

Returns the ID of the campaign currently assigned to the player, or 0 if no campaign is assigned.

## Signature

```lua
GetAssignedCampaignId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| assignedCampaignId | integer | The ID of the campaign currently assigned to the player, or 0 if no campaign is assigned. |

## Example

```lua
local assignedCampaignId = GetAssignedCampaignId()
if assignedCampaignId ~= 0 then
    print("Current campaign ID: " .. assignedCampaignId)
else
    print("No campaign assigned.")
end
