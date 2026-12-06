+++
title = "IsInCampaign"
api_version = "101051"
category = "General"
+++

# IsInCampaign

Checks if the player is currently in a campaign.

## Signature

```lua
IsInCampaign()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inCampaign | bool | Indicates whether the player is currently in a campaign. |

## Example

```lua
if IsInCampaign() then
    print("You are in a campaign.")
else
    print("You are not in a campaign.")
end
