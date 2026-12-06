+++
title = "DoesTributeCardHaveMechanicType"
api_version = "101051"
category = "General"
+++

# DoesTributeCardHaveMechanicType

Checks if a tribute card definition has a specific mechanic type.

## Signature

```lua
DoesTributeCardHaveMechanicType(*integer* _cardDefId_, *[TributeMechanic|#TributeMechanic]* _mechanicType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The tribute card definition ID. |
| mechanicType | [TributeMechanic|#TributeMechanic] | The mechanic type to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasMechanicType | bool | True if the card has the specified mechanic type, otherwise false. |

## Example

```lua
local hasConfine = DoesTributeCardHaveMechanicType(cardDefId, TRIBUTE_MECHANIC_CONFINE_CARDS)
