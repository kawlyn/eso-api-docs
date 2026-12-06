+++
title = "GetCrownCrateIcon"
api_version = "101051"
category = "General"
+++

# GetCrownCrateIcon

Returns the icon texture name for a specified Crown Crate ID.

## Signature

```lua
GetCrownCrateIcon(*integer* _crateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture name for the specified Crown Crate. |

## Example

```lua
local crateId = GetCrownCrateRewardCrateId(rewardId)
local icon = GetCrownCrateIcon(crateId)
