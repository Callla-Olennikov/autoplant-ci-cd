from rest_framework.routers import DefaultRouter
from .views import (EngineViewSet, TransmissionViewSet,
                    CarViewSet, AssembledCarViewSet)

router = DefaultRouter()
router.register(r"engines", EngineViewSet)
router.register(r"transmissions", TransmissionViewSet)
router.register(r"cars", CarViewSet)
router.register(r"assembled", AssembledCarViewSet)

urlpatterns = router.urls