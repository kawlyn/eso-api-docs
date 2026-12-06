+++
title = "GenerateMasterWritRewardText"
api_version = "101051"
category = "General"
+++

# GenerateMasterWritRewardText

Generates the text for the reward section of a master writ tooltip.

## Signature

```lua
GenerateMasterWritRewardText(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link for the master writ. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The text string for the reward section. |

## Example

```lua
local rewardText = GenerateMasterWritRewardText(itemLink)
print(rewardText)
