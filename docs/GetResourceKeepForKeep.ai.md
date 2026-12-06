+++
title = "GetResourceKeepForKeep"
api_version = "101051"
category = "General"
+++

# GetResourceKeepForKeep

Returns the ID of the resource keep associated with a specific parent keep and resource type.

## Signature

```lua
GetResourceKeepForKeep(*integer* _parentKeepId_, *[KeepResourceType|#KeepResourceType]* _resourceType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| parentKeepId | integer | The ID of the parent keep. |
| resourceType | [KeepResourceType|#KeepResourceType] | The type of resource for the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the resource keep. |

## Example

```lua
local resourceKeepId = GetResourceKeepForKeep(parentKeepId, resourceType)
