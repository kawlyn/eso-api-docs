+++
title = "GetKeepResourceType"
api_version = "101051"
category = "General"
+++

# GetKeepResourceType

Returns the specific resource type of a keep, such as Wood or Stone.

## Signature

```lua
GetKeepResourceType(*integer* _keepId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resourceType | [KeepResourceType] | The type of resource for the keep. |

## Example

```lua
local keepId = 12345
local resourceType = GetKeepResourceType(keepId)

if resourceType == RESOURCETYPE_WOOD then
    -- Handle wood resource
end
