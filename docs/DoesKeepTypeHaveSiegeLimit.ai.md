+++
title = "DoesKeepTypeHaveSiegeLimit"
api_version = "101051"
category = "General"
+++

# DoesKeepTypeHaveSiegeLimit

Checks whether a specific keep type has a limit on the number of siege weapons.

## Signature

```lua
DoesKeepTypeHaveSiegeLimit(*[KeepType|#KeepType]* _keepType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepType | [KeepType|#KeepType] | The keep type to check for siege limits. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSiegeLimit | bool | True if the keep type has a siege limit, false otherwise. |

## Example

```lua
if DoesKeepTypeHaveSiegeLimit(keepType) then
