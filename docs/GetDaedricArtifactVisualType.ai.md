+++
title = "GetDaedricArtifactVisualType"
api_version = "101051"
category = "General"
+++

# GetDaedricArtifactVisualType

Returns the visual type identifier for a specific Daedric artifact based on its ID.

## Signature

```lua
GetDaedricArtifactVisualType(*integer* _daedricArtifactId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| daedricArtifactId | integer | The ID of the Daedric artifact. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| artifactVisualType | [DaedricArtifactVisualType|#DaedricArtifactVisualType] | The visual type identifier for the artifact. |

## Example

```lua
local daedricArtifactId = GetLocalPlayerDaedricArtifactId()
local visualType = GetDaedricArtifactVisualType(daedricArtifactId)
self.activeWeapon = self.animationsForArtifactVisualType[visualType]
