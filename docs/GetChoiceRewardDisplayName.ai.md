+++
title = "GetChoiceRewardDisplayName"
api_version = "101051"
category = "General"
+++

# GetChoiceRewardDisplayName

Returns the display name of a choice reward given its ID.

## Signature

```lua
GetChoiceRewardDisplayName(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the choice reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the choice reward. |

## Example

```lua
local rawName = GetChoiceRewardDisplayName(rewardId)
rewardData:SetRawName(rawName)
