+++
title = "RequestActiveTributeCampaignData"
api_version = "101051"
category = "General"
+++

# RequestActiveTributeCampaignData

Requests the initialization state of the active tribute campaign.

## Signature

```lua
RequestActiveTributeCampaignData()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| state | TributePlayerInitializationState | The initialization state of the active tribute campaign. |

## Example

```lua
if RequestActiveTributeCampaignData() == TRIBUTE_PLAYER_INITIALIZATION_STATE_SUCCESS then
    -- Handle success
end
