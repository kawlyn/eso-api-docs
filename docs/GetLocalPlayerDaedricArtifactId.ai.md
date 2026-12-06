+++
title = "GetLocalPlayerDaedricArtifactId"
api_version = "101051"
category = "General"
+++

# GetLocalPlayerDaedricArtifactId

Returns the ID of the Daedric Artifact currently equipped by the local player, or nil if none is equipped.

## Signature

```lua
GetLocalPlayerDaedricArtifactId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| daedricArtifactId | integer:nilable | The ID of the Daedric Artifact equipped by the local player, or nil if none is equipped. |

## Example

```lua
if GetLocalPlayerDaedricArtifactId() == nil then
    -- Handle case where no Daedric Artifact is equipped
end
