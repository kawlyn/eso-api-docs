+++
title = "IsUnderpopBonusEnabled"
api_version = "101051"
category = "General"
+++

# IsUnderpopBonusEnabled

Checks whether the underpop bonus is enabled for a specific alliance in a campaign.

## Signature

```lua
IsUnderpopBonusEnabled(*integer* _campaignId_, *[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| alliance | [Alliance|#Alliance] | The alliance to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBonusEnabled | bool | True if the underpop bonus is enabled, false otherwise. |

## Example

```lua
local isUnderpop = IsUnderpopBonusEnabled(campaignId, ALLIANCE_ALDMERI)
