+++
title = "DoesTributeCardHaveTriggerMechanic"
api_version = "101051"
category = "General"
+++

# DoesTributeCardHaveTriggerMechanic

Checks if a Tribute card definition has a trigger mechanic.

## Signature

```lua
DoesTributeCardHaveTriggerMechanic(cardDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the Tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasTriggerMechanic | bool | True if the card has a trigger mechanic, false otherwise. |

## Example

```lua
local cardDefId = 12345
if DoesTributeCardHaveTriggerMechanic(cardDefId) then
    print("Card has a trigger mechanic.")
end
