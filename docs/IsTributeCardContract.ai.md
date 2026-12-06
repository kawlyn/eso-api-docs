+++
title = "IsTributeCardContract"
api_version = "101051"
category = "General"
+++

# IsTributeCardContract

Checks if a tribute card definition ID represents a contract card.

## Signature

```lua
IsTributeCardContract(cardDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The tribute card definition ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isContract | bool | True if the card is a contract, false otherwise. |

## Example

```lua
local cardDefId = 12345
local isContract = IsTributeCardContract(cardDefId)

if isContract then
    -- Handle contract logic
end
