+++
title = "IsLocalBattlegroundContext"
api_version = "101051"
category = "General"
+++

# IsLocalBattlegroundContext

Checks if the provided battleground context is the local context.

## Signature

```lua
IsLocalBattlegroundContext(battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundContext | integer | The battleground context to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLocal | bool | True if the context is local, false otherwise. |

## Example

```lua
local battlegroundContext = 1
if IsLocalBattlegroundContext(battlegroundContext) then
    print("Context is local")
end
