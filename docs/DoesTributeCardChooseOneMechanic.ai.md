+++
title = "DoesTributeCardChooseOneMechanic"
api_version = "101051"
category = "General"
+++

# DoesTributeCardChooseOneMechanic

Checks if a Tribute card has a "choose one" mechanic.

## Signature

```lua
DoesTributeCardChooseOneMechanic(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the Tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chooseOneMechanic | bool | True if the card has a "choose one" mechanic, otherwise false. |

## Example

```lua
if not hasChoice and DoesTributeCardChooseOneMechanic(cardDefId) then
    hasChoice = true
end
