+++
title = "IsLevelUpRewardChoiceSelected"
api_version = "101051"
category = "General"
+++

# IsLevelUpRewardChoiceSelected

Checks whether a specific reward choice is selected for a given reward source.

## Signature

```lua
IsLevelUpRewardChoiceSelected(*integer* _sourceRewardId_, *integer* _choiceRewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sourceRewardId | integer | The ID of the reward source. |
| choiceRewardId | integer | The ID of the specific choice to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSelectedChoice | bool | True if the choice is selected, false otherwise. |

## Example

```lua
local isSelected = IsLevelUpRewardChoiceSelected(12345, 67890)
