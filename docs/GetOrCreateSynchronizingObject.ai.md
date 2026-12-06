+++
title = "GetOrCreateSynchronizingObject"
api_version = "101051"
category = "General"
+++

# GetOrCreateSynchronizingObject

Creates a new object if one with the given name does not exist, or returns the existing one.

## Signature

```lua
GetOrCreateSynchronizingObject(string name)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the synchronizing object to create or retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| synchronizingObject | object | The existing or newly created synchronizing object. |

## Example

```lua
local syncObject = GetOrCreateSynchronizingObject("PromotionalEventManager")
