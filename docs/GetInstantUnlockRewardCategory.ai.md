+++
title = "GetInstantUnlockRewardCategory"
api_version = "101051"
category = "General"
+++

# GetInstantUnlockRewardCategory

Returns the reward category associated with a specific instant unlock ID.

## Signature

```lua
GetInstantUnlockRewardCategory(instantUnlockId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockId | integer | The ID of the instant unlock. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| instantUnlockCategory | InstantUnlockRewardCategory | The reward category for the instant unlock. |

## Example

```lua
local instantUnlockCategory = GetInstantUnlockRewardCategory(instantUnlockId)
local headerString = GetString("SI_INSTANTUNLOCKREWARDCATEGORY", instantUnlockCategory)
