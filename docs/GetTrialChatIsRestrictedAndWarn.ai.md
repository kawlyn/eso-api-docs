+++
title = "GetTrialChatIsRestrictedAndWarn"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetTrialChatIsRestrictedAndWarn

Checks if trial chat is restricted for the specified channel and target, then warns the user.

## Signature

```lua
GetTrialChatIsRestrictedAndWarn(*[ChannelType|#ChannelType]* _channel_, *string* _target_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| channel | [ChannelType|#ChannelType] | None |
| target | string | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| handled | bool | None |

## Example

```lua
GetTrialChatIsRestrictedAndWarn(newChannel, channelTarget)
