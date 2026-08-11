// rsone019 start - 자주 찾는 정보(레이어)
var selectedInfoLayer = null;   // 선택된 레이어

var layerArr = [
    {
        id: 'LYS0015',
        visible: false,
        params: {
            'FORMAT': 'image/png',
            'VERSION': '1.1.1',
            STYLES: '',
            LAYERS: 'egis:SWL_AODP_AS',
        },
        htmlName: '하수처리구역도',
        config: {
            isZoom: true,
            zoomLevel: 8,
            labelColor: '#144272'
        }
    },
    {
        id: 'LYS0041',
        visible: false,
        params: {
            'FORMAT': 'image/png',
            'VERSION': '1.1.1',
            STYLES: '',
            LAYERS: 'egis:V_OM_MS_VW_FLW',
        },
        htmlName: '에너지 자립률',
        config: {
            isZoom: true,
            zoomLevel: 13,
            labelColor: '#70ad47'
        }
    },
    {
        id: 'LYS0042',
        visible: false,
        params: {
            'FORMAT': 'image/png',
            'VERSION': '1.1.1',
            STYLES: '',
            LAYERS: 'egis:V_OM_MS_VW_BOD',
        },
        htmlName: '가동률 현황',
        config: {
            isZoom: true,
            zoomLevel: 13,
            labelColor: '#144272'

        }
    },
    {
        id: 'LYS0090',
        visible: false,
        params: {
            'FORMAT': 'image/png',
            'VERSION': '1.1.1',
            STYLES: '',
            LAYERS: 'egis:V_OM_MS_VW_TOE_RT2',
        },
        htmlName: '유입농도(BOD) 현황',
        config: {
            isZoom: true,
            zoomLevel: 13,
            labelColor: '#ff0000'
        }
    },
    // {
    //     id: 'LYS0085',
    //     visible: false,
    //     params: {
    //         'FORMAT': 'image/png',
    //         'VERSION': '1.1.1',
    //         STYLES: '',
    //         LAYERS: 'egis:V_SUPPLY_2021_AS',
    //     }
    // },
    // {
    //     id: 'LYS0088',
    //     visible: false,
    //     params: {
    //         'FORMAT': 'image/png',
    //         'VERSION': '1.1.1',
    //         STYLES: '',
    //         LAYERS: 'egis:V_CHRGE_2021_AS',
    //     }
    // },
    // {
    //     id: 'LYS0087',
    //     visible: false,
    //     params: {
    //         'FORMAT': 'image/png',
    //         'VERSION': '1.1.1',
    //         STYLES: '',
    //         LAYERS: 'egis:V_EXTN_2020_AS',
    //     }
    // },
];
$('#layer-list').empty();
layerArr.forEach(function (layer) {
    var layerId = layer.id;
    var defOpacity = 0.5;

    var temp =
        `
            <li class="list-group-item px-0 py-2 d-flex" id="${layerId}" data-is-zoom="${layer.config.isZoom}" data-zoom-level="${layer.config.zoomLevel}">
                <button class="btn btn-sm me-2" type="button"><i class="fa fa-bars"></i></button>
                <div class="col-8 form-check form-switch m-0 layer-desc">
                    <input class="form-check-input layer-visible-checkbox" type="checkbox" role="switch">
                    <label class="form-check-label">${layer.htmlName}</label>
                </div>
                <div class="d-flex gap-2 align-items-center">
                    <i class="fas fa-thumbtack mr-2 label-color-indicator" style="visibility: hidden; color: ${layer.config.labelColor}"></i>
                    <input type="range" class="form-range layer-opacity-range custom-range" min="0" max="1" step="0.1" value="${defOpacity}">
                </div>
            </li>
        `;

    $('#layer-list').append(temp);

    var range = document.querySelector('#' + layerId + ' .custom-range');
    new bootstrap.Tooltip(range, {
        boundary: 'window',
        title: `불투명도: ${defOpacity * 100}%`,
        trigger: 'hover',
        placement: 'right',
    });

    var layer = new ol.layer.Image({
        id: layerId,
        visible: layer.visible,
        source: new ol.source.ImageWMS({
            ratio: 1,
            url: imgGeoServer + '/egis/wms',
            params: layer.params,
            imageLoadFunction: function (image, src) { //post방식 20221208
                //tileLoadFunction: function(image, src) { //post방식 20221208
                //Access-Control-Allow-Origin 문제 http://www.gisdeveloper.co.kr/?p=6162
                // https://gis.stackexchange.com/questions/175057/openlayers-3-wms-styling-using-sld-body-and-post-request
                var img = image.getImage();
                if (typeof window.btoa === 'function') {
                    var xhr = new XMLHttpRequest();
                    var dataEntries = src.split("&");
                    var url;
                    var params = "";
                    for (var i = 0; i < dataEntries.length; i++) {
                        //console.log("dataEntries[i]", dataEntries[i]);
                        if (i === 0) {
                            url = dataEntries[i];
                        } else {
                            params = params + "&" + dataEntries[i];
                        }
                    }
                    //console.log("url", url);
                    xhr.open('POST', url, true);

                    xhr.responseType = 'arraybuffer';
                    xhr.onload = function (e) {
                        if (this.status === 200) {
                            //console.log("this.response", this.response);
                            var uInt8Array = new Uint8Array(this.response);
                            var i = uInt8Array.length;
                            var binaryString = new Array(i);
                            while (i--) {
                                binaryString[i] = String.fromCharCode(uInt8Array[i]);
                            }
                            var data = binaryString.join('');
                            var type = xhr.getResponseHeader('content-type');
                            if (type.indexOf('image') === 0) {
                                img.src = 'data:' + type + ';base64,' + window.btoa(data);
                            }
                        }
                    };
                    xhr.setRequestHeader("Content-type", "application/x-www-form-urlencoded");
                    //xhr.setRequestHeader("Content-length", params.length);
                    //xhr.setRequestHeader("Connection", "close");
                    xhr.send(params);
                } else {
                    img.src = src;
                }
            }
        })
    });
    layer.setOpacity(0.5);
    rsMapCore.getMainMap().addLayer(layer);
});

var sortable = new Sortable(document.getElementById('layer-list'), {
    handle: 'button',
    animation: 200,
    onEnd: function (evt) {
        var layers = $('#layer-list .list-group-item');
        layers.each(function (index) {
            var layerId = $(this).attr('id');
            var layer = getLayerByLayerId(layerId);
            layer.setZIndex(layers.length - index);
        });

        rsMapCore.refreshMaps();
    }
});

var toggleInfoLayer = function (layer, selectedBtn) {
    var nowZoom = rsMapCore.getMainMap().getView().getZoom();
    var targetZoom = selectedBtn.data('zoom-level');

    if (selectedBtn.data('is-zoom') && nowZoom <= targetZoom) {
        rsMapCore.getMainMap().getView().setZoom(targetZoom);
    }
}

$(document).on('change', '.layer-opacity-range', function (evt) {
    var layerId = $(this).closest('.list-group-item').attr('id');
    var layer = getLayerByLayerId(layerId);
    var tooltip = bootstrap.Tooltip.getInstance(this);
    tooltip.setContent({'.tooltip-inner': '불투명도: ' + this.value * 100 + '%'});
    layer.setOpacity(evt.target.value);
    rsMapCore.refreshMaps();
});

$(document).on('change', '.layer-visible-checkbox', function () {
    var selectedBtn = $(this);
    var item = $(this).closest('.list-group-item');
    var id = item.attr('id');
    var layer =  getLayerByLayerId(id);

    console.log(layer);

    if ($(this).is(':checked')) {
        item.find('.label-color-indicator').css('visibility', 'visible');
        layer.setVisible(true);
    } else {
        item.find('.label-color-indicator').css('visibility', 'hidden');
        layer.setVisible(false);
    }

    var nowZoom = rsMapCore.getMainMap().getView().getZoom();
    var targetZoom = item.data('zoom-level');

    // html에 zoom-level is-zoom 설정하기
    if (item.data('is-zoom') && nowZoom <= targetZoom) {
        rsMapCore.getMainMap().getView().setZoom(targetZoom);
    }
});

function getLayerByLayerId(layerId) {
    var layers = rsMapCore.getMainMap().getLayers().getArray();

    for (var i = 0; i < layers.length; i++) {
        if (layers[i].get('id') === layerId) {
            return layers[i];
        }
    }


}
// rsone019 end