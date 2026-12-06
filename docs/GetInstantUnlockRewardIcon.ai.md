+++
title = "GetInstantUnlockRewardIcon"
api_version = "101051"
category = "General"
+++

# GetInstantUnlockRewardIcon

Returns the icon texture name for a specific instant unlock reward ID.

## Signature

```lua
GetInstantUnlockRewardIcon(instantUnlockId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockId | integer | The ID of the instant unlock reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture name for the instant unlock reward. |

## Example

```lua
local instantUnlockId = 12345
local icon = GetInstantUnlockRewardIcon(instantUnlockId)
