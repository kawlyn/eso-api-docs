+++
title = "RegisterForAssignedCampaignData"
api_version = "101051"
category = "General"
+++

# RegisterForAssignedCampaignData

Registers the player for assigned campaign data updates.

## Signature

```lua
RegisterForAssignedCampaignData()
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
local needsData = self.needsDataFunction()
if self.needsData ~= needsData then
    self.needsData = needsData
    if needsData then
        RegisterForAssignedCampaignData()
    else
        UnregisterForAssignedCampaignData()
    end
end
