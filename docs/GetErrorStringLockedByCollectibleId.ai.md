+++
title = "GetErrorStringLockedByCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetErrorStringLockedByCollectibleId

Returns the collectible ID associated with a specific error string ID, typically used to identify locked collectibles when a requirement fails.

## Signature

```lua
GetErrorStringLockedByCollectibleId(*integer* _errorStringId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| errorStringId | integer | The ID of the error string to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lockedByCollectibleId | integer | The ID of the collectible that is locked, or 0 if none. |

## Example

```lua
local errorStringId = 12345
local collectibleId = GetErrorStringLockedByCollectibleId(errorStringId)
if collectibleId ~= 0 then
    local collectibleData = ZO_COLLECTIBLE_DATA_MANAGER:GetCollectibleDataById(collectibleId)
    ZO_Dialogs_ShowCollectibleRequirementFailedPlatformDialog(collectibleData, "Message")
end
