+++
title = "UnregisterForUpdate"
api_version = "101051"
category = "General"
+++

# UnregisterForUpdate

Removes a registered update function by name.

## Signature

```lua
UnregisterForUpdate(*string* _name_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the update function to unregister. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ret | bool | None |

## Example

```lua
EVENT_MANAGER:UnregisterForUpdate("WaitForPreloginWorld")
