+++
title = "UnregisterForAssignedCampaignData"
api_version = "101051"
category = "General"
+++

# UnregisterForAssignedCampaignData

Stops listening for updates to assigned campaign data.

## Signature

```lua
UnregisterForAssignedCampaignData()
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
if not needsData then
    UnregisterForAssignedCampaignData()
end
