+++
title = "GetInstantUnlockRewardDisplayName"
api_version = "101051"
category = "General"
+++

# GetInstantUnlockRewardDisplayName

Returns the display name of an instant unlock reward based on its ID.

## Signature

```lua
GetInstantUnlockRewardDisplayName(*integer* _instantUnlockId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockId | integer | The ID of the instant unlock reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the instant unlock reward. |

## Example

```lua
local displayName = GetInstantUnlockRewardDisplayName(instantUnlockId)
