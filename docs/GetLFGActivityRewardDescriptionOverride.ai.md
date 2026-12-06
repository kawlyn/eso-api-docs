+++
title = "GetLFGActivityRewardDescriptionOverride"
api_version = "101051"
category = "General"
+++

# GetLFGActivityRewardDescriptionOverride

Retrieves a custom description string for a specific LFG activity reward item.

## Signature

```lua
GetLFGActivityRewardDescriptionOverride(rewardUIDataId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardUIDataId | integer | The unique identifier for the reward item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| descriptionOverride | string | The custom description string for the reward. |

## Example

```lua
local description = GetLFGActivityRewardDescriptionOverride(rewardUIDataId)
