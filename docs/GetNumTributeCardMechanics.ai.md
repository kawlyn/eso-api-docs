+++
title = "GetNumTributeCardMechanics"
api_version = "101051"
category = "General"
+++

# GetNumTributeCardMechanics

Returns the number of mechanics for a specific tribute card definition and activation source.

## Signature

```lua
GetNumTributeCardMechanics(*integer* _cardDefId_, *[TributeMechanicActivationSource|#TributeMechanicActivationSource]* _activationSource_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The ID of the tribute card definition. |
| activationSource | [TributeMechanicActivationSource|#TributeMechanicActivationSource] | The source of the mechanic activation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMechanics | integer | The number of mechanics for the specified card and activation source. |

## Example

```lua
local numMechanics = GetNumTributeCardMechanics(cardDefId, TRIBUTE_MECHANIC_ACTIVATION_SOURCE_ATTACK)
