+++
title = "ChangeRemoteTopLevel"
api_version = "101051"
category = "General"
+++

# ChangeRemoteTopLevel

Triggers a remote top-level window change based on the specified origin and request type.

## Signature

```lua
ChangeRemoteTopLevel(*[SceneManagerMessageOrigin|#SceneManagerMessageOrigin]* _messageOrigin_, *[RemoteSceneRequestType|#RemoteSceneRequestType]* _requestType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| messageOrigin | [SceneManagerMessageOrigin|#SceneManagerMessageOrigin] | The origin of the message requesting the change. |
| requestType | [RemoteSceneRequestType|#RemoteSceneRequestType] | The type of request, such as hiding or showing a top-level window. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ChangeRemoteTopLevel(ZO_REMOTE_SCENE_CHANGE_ORIGIN, REMOTE_SCENE_REQUEST_TYPE_HIDE)
