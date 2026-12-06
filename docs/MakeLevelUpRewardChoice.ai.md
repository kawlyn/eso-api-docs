+++
title = "MakeLevelUpRewardChoice"
api_version = "101051"
category = "General"
+++

# MakeLevelUpRewardChoice

Selects a specific reward choice for a level-up reward based on the parent choice ID.

## Signature

```lua
MakeLevelUpRewardChoice(*integer* _sourceRwardId_, *integer* _choiceRewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sourceRwardId | integer | The ID of the parent reward choice. |
| choiceRewardId | integer | The ID of the specific reward to choose. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local parentRewardId = 12345
local choiceRewardId = 67890
MakeLevelUpRewardChoice(parentRewardId, choiceRewardId)
