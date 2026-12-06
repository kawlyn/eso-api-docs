+++
title = "GetInstantUnlockRewardDescription"
api_version = "101051"
category = "General"
+++

# GetInstantUnlockRewardDescription

Returns the description string for a specific instant unlock reward based on the provided ID.

## Signature

```lua
GetInstantUnlockRewardDescription(*integer* _instantUnlockId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockId | integer | The ID of the instant unlock reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the instant unlock reward. |

## Example

```lua
local instantUnlockDescription = GetInstantUnlockRewardDescription(instantUnlockId)
