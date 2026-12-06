+++
title = "GetDaedricArtifactDisplayName"
api_version = "101051"
category = "General"
+++

# GetDaedricArtifactDisplayName

Returns the localized display name of a Daedric Artifact given its ID.

## Signature

```lua
GetDaedricArtifactDisplayName(integer daedricArtifactId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| daedricArtifactId | integer | The ID of the Daedric Artifact. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| artifactDisplayName | string | The localized display name of the Daedric Artifact. |

## Example

```lua
local daedricArtifactName = GetDaedricArtifactDisplayName(daedricArtifactId)
