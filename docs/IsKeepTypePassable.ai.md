+++
title = "IsKeepTypePassable"
api_version = "101051"
category = "General"
+++

# IsKeepTypePassable

Determines whether a specific keep type allows passage.

## Signature

```lua
IsKeepTypePassable(*[KeepType|#KeepType]* _keepType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepType | KeepType | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPassable | bool | None |

## Example

```lua
if IsKeepTypePassable(keepType) then
