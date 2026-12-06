+++
title = "IsInteractingWithMyAssistant"
api_version = "101051"
category = "General"
+++

# IsInteractingWithMyAssistant

Checks if the player is currently interacting with their assistant.

## Signature

```lua
IsInteractingWithMyAssistant()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAssistant | bool | Returns `true` if the player is interacting with their assistant, otherwise `false`. |

## Example

```lua
if IsInteractingWithMyAssistant() then
    -- Logic to handle dismissal
end
