+++
title = "IsKeepTravelBlockedByDaedricArtifact"
api_version = "101051"
category = "General"
+++

# IsKeepTravelBlockedByDaedricArtifact

Checks whether travel to a specific keep is blocked because the player is carrying a Daedric artifact.

## Signature

```lua
IsKeepTravelBlockedByDaedricArtifact(*integer* _keepId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKeepTravelBlockedByDaedricArtifact | bool | True if travel is blocked, false otherwise. |

## Example

```lua
if IsKeepTravelBlockedByDaedricArtifact(keepId) then
    -- Handle blocked travel
end
