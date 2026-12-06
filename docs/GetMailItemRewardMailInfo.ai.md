+++
title = "GetMailItemRewardMailInfo"
api_version = "101051"
category = "General"
+++

# GetMailItemRewardMailInfo

Retrieves the sender, subject, and body text of a mail item reward.

## Signature

```lua
GetMailItemRewardMailInfo(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the mail item reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sender | string | The sender of the mail. |
| subject | string | The subject line of the mail. |
| body | string | The body text of the mail. |

## Example

```lua
local sender, subject, body = GetMailItemRewardMailInfo(rewardId)
